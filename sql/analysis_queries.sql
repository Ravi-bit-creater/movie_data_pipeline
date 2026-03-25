-- 1. View all cleaned movie data
select * from movies_silver;

-- 2. View gold summary data
select * from movies_gold;

-- 3. Top 5 highest rated movies
select title, genre, rating 
from movies_silver 
order by rating desc limit 5;

--4. Top 5 highest revenue movies
select title, genre, revenue_million
from movies_silver
order by revenue_million desc limit 5;

-- 5. Average rating by language
select language, round(avg(rating)::numeric, 2) as avg_rating
from movies_silver
group by language
order by avg_rating desc;

-- 6. Total revenue by genre
SELECT genre, round(sum(revenue_million)::numeric, 2) AS total_revenue
from movies_silver
group by genre
order by total_revenue desc;

-- 7. Movie released after 2015
select title, release_year, genre
from movies_silver
where release_year > 2015
order by release_year;

-- 8. Movies with rating greater than 8
select title, genre, rating
from movies_silver
where rating > 8
order by rating desc;

-- 9. Genre wise movie count
select genre, count(*) as movie_count
from movies_silver
group by genre
order by movie_count desc;

-- 10. Profit on each movie
select title, budget_million, revenue_million,
(revenue_million - budget_million) as profit_million
from movies_silver
order by profit_million desc;

-- 11. Join fact and dim table 
select    
	d.movie_id,
    d.title,
    d.genre,
    d.release_year,
    d.language,
    f.rating,
    f.budget_million,
    f.revenue_million,
    f.profit_million
from dim_movies d
join fact_movies_finance f
on d.movie_id = f.movie_id;

-- 12. Top 5 most profitable movie
select d.title, d.genre, f.profit_million 
from dim_movies d 
join fact_movies_finance f 
on d.movie_id = f.movie_id
order by f.profit_million desc
limit 5;

-- 13. Average profit by genre
select d.genre, round(avg(f.profit_million)::numeric, 2) as avg_profit
from dim_movies d
join fact_movies_finance f
on d.movie_id = f.movie_id
group by d.genre
order by avg_profit desc;

-- 14. Average rating by genre
select d.genre, round(avg(f.rating)::numeric, 2) as avg_rating
from dim_movies d
join fact_movies_finance f
on d.movie_id = f.movie_id
group by d.genre
order by avg_rating desc;

-- 15. Language wise total revenue
select d.language, round(sum(f.revenue_million)::numeric, 2) as total_revenue
from dim_movies d
join fact_movies_finance f
on d.movie_id = f.movie_id
group by d.language
order by total_revenue desc;
