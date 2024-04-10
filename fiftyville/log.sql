-- Keep a log of any SQL queries you execute as you solve the mystery.


-- We know that the theft took place on July 28, 2023 in Humphrey Street. We can find out the description using the crime_scene_reports table.
SELECT description FROM crime_scene_reports WHERE day = '28' AND month = '07' AND year = '2023' AND street = 'Humphrey Street';

-- we got:
-- Theft of the CS50 duck took place at 10:15am at the Humphrey Street bakery.
-- Interviews were conducted today with three witnesses who were present at the time – each of their interview transcripts mentions the bakery.
-- Littering took place at 16:36. No known witnesses.

-- german:
-- Der Diebstahl der CS50-Ente fand um 10:15 Uhr in der Bäckerei in der Humphrey Street statt.
-- Heute wurden drei Zeugen befragt, die zur Tatzeit anwesend waren - in jedem ihrer Gesprächsprotokolle wird die Bäckerei erwähnt.
-- Die Vermüllung fand um 16:36 Uhr statt. Keine Zeugen bekannt.


-------------------------------------------------------------------------------------------------------------------------------------------------


