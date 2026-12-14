import { useEffect, useState } from "react";

const MultipleReturnsBasics = () => {
  // while fetching data
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    setTimeout(() => {
      // done fetching data
      setIsLoading(false);
    }, 3000);
  }, []);

  // can return entire app
  if (isLoading) {
    return (
      <div>
        <h2>Multiple Returns Basics</h2>
        <h2>Loading...</h2>
      </div>
    );
  }

  return (
    <div>
      <h2>Multiple Returns Basics</h2>
      <h2>My App</h2>
    </div>
  );
};
export default MultipleReturnsBasics;
