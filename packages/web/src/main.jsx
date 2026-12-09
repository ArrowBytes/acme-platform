import React from "react";
import ReactDOM from "react-dom/client";
import axios from "axios";
import { schema } from "@acme/shared";

function App() {
  const [items, setItems] = React.useState([]);
  React.useEffect(() => {
    axios.get("/api/items").then((res) => setItems(res.data.filter((i) => schema.safeParse(i).success)));
  }, []);
  return <ul>{items.map((i) => <li key={i.id}>{i.name}</li>)}</ul>;
}

ReactDOM.createRoot(document.getElementById("root")).render(<App />);
