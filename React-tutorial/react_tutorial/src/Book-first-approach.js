const Book1 = () => {
  return (
    <article className="book">
      <Image />
      <Title />
      <Author />
    </article>
  );
};

const Image = () => {
  return (
    <img
      src="https://m.media-amazon.com/images/I/81xr8NFcd9L._SY466_.jpg"
      alt="The Small and the Mighty"
    />
  );
};

const Title = () => {
  return <h2>The Small and the Mighty</h2>;
};

const Author = () => {
  const inlineHeadingStyles = {
    color: "#617d98",
    fontSize: "0.75rem",
    marginTop: "0.5rem",
  };
  return <h4 style={inlineHeadingStyles}>Jordan Moore </h4>;
};

export default Book1;
