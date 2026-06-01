import { Routes, Route } from "react-router-dom";

import Navbar from "./components/Navbar";

import HomePage from "./pages/HomePage";
import UploadContractPage from "./pages/UploadContractPage";
import ContractsPage from "./pages/ContractsPage";
import CompareContractsPage from "./pages/CompareContractsPage";
import RiskReportPage from "./pages/RiskReportPage";

function App() {
  return (
    <>
      <Navbar />

      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/upload" element={<UploadContractPage />} />
        <Route path="/contracts" element={<ContractsPage />} />
        <Route path="/compare" element={<CompareContractsPage />} />
        <Route path="/risk-report/:comparisonId" element={<RiskReportPage />} />
      </Routes>
    </>
  );
}

export default App;