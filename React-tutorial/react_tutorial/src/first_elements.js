import React from "react";

const Person = () => <h2>john doe</h2>;
const Message = () => {
  return <p>My meessage</p>;
};

function Greeting() {
  return (
    <React.Fragment>
      <div className="something">
        <h1>My First Component</h1>
      </div>
      <div>
        <h2> Component </h2>
      </div>
      {/* remember to add closing tags */}
      <input type="text" className="abc" />
      <Person />
      <Message />
    </React.Fragment>
  );
}

// function Greeting() {
//   return React.createElement('h2', {}, 'hello world')
// }

export default Greeting;
