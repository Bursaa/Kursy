import React from "react";
import ReactDOM from "react-dom/client";
import Greeting from "./first_elements.js";
import BookList from "./Book_Store.js";

const root = ReactDOM.createRoot(document.getElementById("root"));
// root.render(<Greeting />);

root.render(<BookList />);
