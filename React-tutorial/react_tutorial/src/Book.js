const Book = (props) => {
  const { img, title, author, getBook, id, number, children } = props;
  const getSingleBook = () => {
    getBook(id);
  };
  return (
    <article className="book">
      <img src={img} alt={title} />
      <h2>{title}</h2>
      <button onClick={getSingleBook}>display title</button>
      <h4>{author} </h4>
      {children}
      <span className="number">{`# ${number + 1}`}</span>
    </article>
  );
};

export default Book;
