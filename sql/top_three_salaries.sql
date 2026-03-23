with src as (SELECT name, e.department_id,d.department_name,salary,
  dense_rank() over(partition by e.department_id order by salary desc)
  from employee as e
  inner join department  as d
  on e.department_id = d.department_id
  )

select department_name,name,salary
from src as s
where dense_rank <= 3
order by department_name  ,salary desc , name
