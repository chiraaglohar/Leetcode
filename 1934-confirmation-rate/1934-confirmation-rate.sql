select user_id, round(sum(flag)/ count(*), 2) as confirmation_rate
from (
    select s.user_id,
        case 
            when action is null then 0
            when action = 'timeout' then 0
            else 1
        END flag
    from signups s
    left join confirmations c
    on s.user_id = c.user_id
) t
group by s.user_id
ORDER BY ROUND(SUM(flag) / COUNT(*), 2);