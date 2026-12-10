import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useState,
  type ReactNode,
} from "react";
import { checkHealth, getApiDisplayUrl } from "../api/client";

export type ApiStatus = "checking" | "online" | "degraded" | "offline" | "waking";

interface ApiStatusContextValue {
  status: ApiStatus;
  apiUrl: string;
  errorMessage: string | null;
  missingEnv: string[];
  recheck: () => Promise<void>;
}

const ApiStatusContext = createContext<ApiStatusContextValue | null>(null);

export function ApiStatusProvider({ children }: { children: ReactNode }) {
  const [status, setStatus] = useState<ApiStatus>("checking");
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [missingEnv, setMissingEnv] = useState<string[]>([]);
  const apiUrl = getApiDisplayUrl();

  const recheck = useCallback(async () => {
    setStatus("checking");
    setErrorMessage(null);
    setMissingEnv([]);

    try {
      const health = await checkHealth((phase) => setStatus(phase));
      const missing = Array.isArray(health.missing_env) ? health.missing_env : [];
      if (health.configured === false || health.status === "degraded") {
        setStatus("degraded");
        setMissingEnv(missing);
        const where = import.meta.env.PROD ? "on the host" : "in backend/.env";
        setErrorMessage(
          missing.length
            ? `The API is running, but these variables are missing ${where}: ${missing.join(", ")}.`
            : `The API is running in a limited mode. Add the required keys ${where} and restart.`
        );
        return;
      }
      setStatus("online");
    } catch (err) {
      const message = err instanceof Error ? err.message : "Cannot reach the backend API.";
      if (message.includes("timed out") || message.includes("waking")) {
        setStatus("waking");
      } else {
        setStatus("offline");
      }
      setErrorMessage(message);
    }
  }, []);

  useEffect(() => {
    recheck();
  }, [recheck]);

  return (
    <ApiStatusContext.Provider
      value={{ status, apiUrl, errorMessage, missingEnv, recheck }}
    >
      {children}
    </ApiStatusContext.Provider>
  );
}

export function useApiStatus() {
  const ctx = useContext(ApiStatusContext);
  if (!ctx) throw new Error("useApiStatus must be used within ApiStatusProvider");
  return ctx;
}
