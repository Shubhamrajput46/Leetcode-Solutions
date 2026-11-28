# Write your MySQL query statement below
select d.name AS Department,
e.name as Employee ,
e.salary as salary

from employee e
join department d
on e.departmentId = d.id
join (
    select departmentId ,max(salary) as max_salary 
    from employee
    group by departmentId
) m
on e.departmentId = m.departmentId 
and e.salary=m.max_salary;