import React from "react";
import "./Book_Store.css";
import { books } from "./books";
import Book from "./Book";
import EventExamples from "./EventHandler";

function BookList() {
  const getBook = (id) => {
    const book = books.find((book) => book.id === id);
    console.log(book);
  };

  return (
    <>
      <h1>Best Sellers</h1>
      <div style={{ paddingTop: "1rem", alignContent: "center" }}>
        <EventExamples />
        <section className="booklist">
          {/* <Book
        author={firstBook.author}
        title={firstBook.title}
        img={firstBook.img}
      >
        Children text
      </Book>

      <Book
        author={secondBook.author}
        title={secondBook.title}
        img={secondBook.img}
      /> */}
          {/* mapping books to Book object*/}
          {books.map((book, index) => {
            return (
              //...books copy the book element to the props
              <Book {...book} key={book.id} getBook={getBook} number={index}>
                Children text
              </Book>
            );
          })}
        </section>
      </div>
    </>
  );
}

export default BookList;
