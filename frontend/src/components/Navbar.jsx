import { Link } from "react-router-dom";

function Navbar() {
  return (
    <nav
      style={{
        background: "#111827",
        color: "white",
        padding: "16px 0",
      }}
    >
      <div
        className="container"
        style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center",
          gap: "16px",
        }}
      >
        <Link to="/" style={{ fontWeight: "bold", fontSize: "20px" }}>
          ContractLens AI
        </Link>

        <div style={{ display: "flex", gap: "16px", flexWrap: "wrap" }}>
          <Link to="/">Ana Sayfa</Link>
          <Link to="/upload">Sözleşme Yükle</Link>
          <Link to="/contracts">Sözleşmeler</Link>
          <Link to="/compare">Karşılaştır</Link>
        </div>
      </div>
    </nav>
  );
}

export default Navbar;