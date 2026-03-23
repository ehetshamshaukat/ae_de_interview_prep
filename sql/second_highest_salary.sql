SELECT salary as second_highest_salary 
FROM employee
where salary < (select max(salary) from employee)
order by salary desc
limit 1