SELECT people.name FROM people JOIN stars ON people.id = stars.person_id JOIN ratings ON stars.movie_id = ratings.movie_id WHERE ratings.rating >= 9.0;
