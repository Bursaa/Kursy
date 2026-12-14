import { data } from "../../../data";
import React from "react";

const UseStateArray = () => {
  const [people, setPeople] = React.useState(data);

  const removeItem = (id) => {
    console.log(id);
    const newPeople = people.filter((person) => person.id !== id);
    setPeople(newPeople);
  };

  const removeAllItems = () => {
    setPeople([]);
  };

  return (
    <div>
      <h2>useState array example</h2>
      {people.map((person) => {
        const { id, name } = person;
        // console.log(id, name);
        return (
          <div key={id}>
            <h4>{name}</h4>
            <button type="button" onClick={() => removeItem(id)}>
              remove
            </button>
          </div>
        );
      })}
      <button
        type="button"
        style={{ marginTop: "2rem" }}
        className="btn"
        onClick={removeAllItems}
      >
        remove all
      </button>
    </div>
  );
};

export default UseStateArray;
