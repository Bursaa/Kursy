import { useState } from "react";

const UseStateGotcha = () => {
  const [value, setValue] = useState(0);

  const handleClick = () => {
    // this won't work becouse of the setTimeout (we need to use function inside setValue)
    // setTimeout(() => {
    // console.log('clicked the button');
    //   setValue(value + 1);
    // }, 3000);
    setTimeout(() => {
      console.log("clicked the button");
      setValue((currentState) => {
        const newstate = currentState + 1;
        // other set value (we can access current Value of State)
        return newstate;
      });
    }, 3000);
  };
  return (
    <div>
      <h2>useState "gotcha"</h2>
      <h1>{value}</h1>
      <button className="btn" onClick={handleClick}>
        increase
      </button>
    </div>
  );
};

export default UseStateGotcha;
