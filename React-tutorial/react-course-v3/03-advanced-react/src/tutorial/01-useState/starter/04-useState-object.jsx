import { useState } from "react";

const UseStateObject = () => {
  // const [name, setName] = useState("peter");
  // const [age, setAge] = useState(24);
  // const [hobby, setHobby] = useState("read books");

  const [person, setPerson] = useState({
    name: "peter",
    age: 24,
    hobby: "read books",
  });

  const displayPerson = () => {
    // setName("john");
    // setAge(28);
    // setHobby("scream at the computer");

    setPerson({ name: "john", age: 28, hobby: "scream at the computer" });

    // setting only one of properties of object
    // setPerson({ ...person, name: "sussan" });
  };

  return (
    <>
      <h2>useState object example</h2>
      <h3>name: {person.name}</h3>
      <h3>age: {person.age}</h3>
      <h4>Enjoys To: {person.hobby}</h4>
      <button className="btn" onClick={displayPerson}>
        show john
      </button>
    </>
  );
};

export default UseStateObject;
