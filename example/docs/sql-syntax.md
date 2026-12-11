# Reading rows with SELECT

A basic `SELECT` query names the columns to return and the table to read.
Use `WHERE` to restrict which rows are returned.

## Syntax

<figure class="syntax-diagram" markdown="1" tabindex="0">

![SELECT column FROM table, optionally followed by WHERE expression](select-grammar.svg)

<figcaption>A simplified single-table SELECT query.</figcaption>
</figure>

## Example

~~~sql
SELECT title
FROM books
WHERE published_year >= 2020;
~~~

This query returns the titles of books published in 2020 or later.
