import "katex/dist/katex.min.css";
import { StrictMode } from "react";
import { createRoot } from "react-dom/client";
import App from "./App";
import { CircuitsPaperPage } from "./components/CircuitsPaperPage";
import { Toasts } from "./components/ui";
import "./styles.css";

const isPaperSheet = new URLSearchParams(window.location.search).get("sheet") === "circuits";

createRoot(document.getElementById("root")!).render(
  <StrictMode>
    {isPaperSheet ? (
      <CircuitsPaperPage />
    ) : (
      <Toasts>
        <App />
      </Toasts>
    )}
  </StrictMode>,
);
