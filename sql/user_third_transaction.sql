with src as  (  SELECT user_id,spend,transaction_date,
        dense_rank() over(partition by user_id order by date(transaction_date)) as trans_order
        FROM transactions)

select user_id,spend,transaction_date from src
where trans_order = 3