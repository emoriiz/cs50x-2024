SELECT movies.title FROM movies JOIN stars ON stars.movie_id = movies.id JOIN people ON people.id =  JOIN ratings ON movies.id = ratings.movie_id LIMIT 5;
