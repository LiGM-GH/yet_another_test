import React, { useEffect, useState } from "react";

/**
  * @param {number} value 
  * @param {(string) => void} setValue 
  */
async function getValues(setValue, value) {
  const values = await fetch("/api/parkings/soap?" + new URLSearchParams({ "value": value }));

  console.log("values: ", values);
  if (values.ok) {
    setValue(values.text())
  }
}

function App() {
  const [query, setQuery] = useState(81);
  const [value, setValue] = useState(null);

  useEffect(() => {
    getValues(setValue, query)
  }, []);

  return <h1>
    <input onInput={(val) => {
      console.log("val: ", val.target.value);
      setQuery(val.target.value)
    }} value={query} />
    <button onClick={() => { getValues(setValue, query); }} />
    {value}
  </h1>
}

export default App;
