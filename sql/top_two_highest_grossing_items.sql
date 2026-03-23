with src as (SELECT category, product, sum(spend) as total_spend,
  dense_rank() over(partition by category order by sum(spend) desc)
FROM product_spend
where extract(year from transaction_date) = 2022
group by category,product
order by category, total_spend desc,product
)

select category, product,total_spend
from src 
where dense_rank <=2 
