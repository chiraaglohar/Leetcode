select p.product_id, ifnull(round(sum(price*units)/sum(units),2),0) as average_price
from prices p
left join UnitsSold u
on p.product_id = u.product_id and
u.purchase_date BETWEEN start_date AND end_date
group by p.product_id