import { AlertCircle, RefreshCw, Server, X } from "lucide-react";
import { useState } from "react";
import { RENDER_BACKEND_URL } from "../api/client";
import { useApiStatus } from "../context/ApiStatusContext";
import Button from "./ui/Button";

export default function ApiStatusBanner() {
  const { status, apiUrl, errorMessage, recheck } = useApiStatus();
  const [dismissed, setDismissed] = useState(false);

  if (status === "online" || dismissed) return null;

  const isDegraded = status === "degraded";
  const isWaking = status === "waking";
  const isChecking = status === "checking";

  return (
    <div className={`api-banner api-banner--${status}`}>
      <div className="api-banner-inner">
        <div className="api-banner-icon">
          {isWaking ? (
            <RefreshCw size={20} className="spin" />
          ) : isDegraded ? (
            <AlertCircle size={20} />
          ) : (
            <Server size={20} />
          )}
        </div>
        <div className="api-banner-content">
          <strong>
            {isChecking && (import.meta.env.PROD ? "Connecting to the hosted API..." : "Checking the local API...")}
            {isWaking && "The hosted API is waking up. This can take about a minute."}
            {isDegraded && "API keys are missing"}
            {status === "offline" && "The API is not reachable"}
          </strong>
          <p>
            {isDegraded ? (
              errorMessage
            ) : isWaking ? (
              <>
                Free hosting sleeps after inactivity. Open{" "}
                <a href={`${RENDER_BACKEND_URL}/health`} target="_blank" rel="noopener noreferrer">
                  the health check
                </a>
                , then retry.
              </>
            ) : status === "offline" ? (
              <>
                {errorMessage}
                <br />
                Target: <code>{apiUrl}</code>
              </>
            ) : isChecking ? (
              import.meta.env.PROD ? "Checking the hosted API..." : "Looking for the API on port 8000."
            ) : (
              "Looking for the API on port 8000."
            )}
          </p>
        </div>
        <div className="api-banner-actions">
          {!isWaking && (
            <Button variant="secondary" size="sm" onClick={() => recheck()}>
              <RefreshCw size={14} />
              Retry
            </Button>
          )}
          <button
            className="api-banner-dismiss"
            onClick={() => setDismissed(true)}
            aria-label="Dismiss"
          >
            <X size={16} />
          </button>
        </div>
      </div>
    </div>
  );
}
