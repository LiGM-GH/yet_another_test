import App from "./components/App.js";
import { createRoot } from "react-dom/client";
import React from "react";

console.log("App: ", App);

window.onload = () => {
    const elem = document.getElementById("react-root");
    console.log("elem: ", elem);
    createRoot(elem).render(<App />)
};
