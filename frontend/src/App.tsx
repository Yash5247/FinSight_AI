import { Routes, Route } from "react-router-dom";
import Layout from "./components/Layout";
import HomePage from "./components/HomePage";
import UploadPage from "./components/UploadPage";
import ChatPage from "./components/ChatPage";
import ResearchPage from "./components/ResearchPage";
import BenchmarkPage from "./components/BenchmarkPage";
import { DocumentProvider } from "./context/DocumentContext";
import { ApiStatusProvider } from "./context/ApiStatusContext";

export default function App() {
  return (
    <ApiStatusProvider>
      <DocumentProvider>
        <Layout>
          <Routes>
            <Route path="/" element={<HomePage />} />
            <Route path="/upload" element={<UploadPage />} />
            <Route path="/chat" element={<ChatPage />} />
            <Route path="/research" element={<ResearchPage />} />
            <Route path="/benchmark" element={<BenchmarkPage />} />
          </Routes>
        </Layout>
      </DocumentProvider>
    </ApiStatusProvider>
  );
}
