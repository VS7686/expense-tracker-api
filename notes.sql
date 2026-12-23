create table expenses (
    id serial primary key ,
    name text not null ,
    amount numeric(10,2) not null ,
    date date 
) ;