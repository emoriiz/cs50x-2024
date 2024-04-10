-- Keep a log of any SQL queries you execute as you solve the mystery.


-- We know that the theft took place on July 28, 2023 in Humphrey Street. We can find out the description using the crime_scene_reports table.
SELECT description
FROM crime_scene_reports
WHERE day = '28' AND month = '07' AND year = '2023' AND street = 'Humphrey Street';

-- we got:
-- Theft of the CS50 duck took place at 10:15am at the Humphrey Street bakery.
-- Interviews were conducted today with three witnesses who were present at the time – each of their interview transcripts mentions the bakery.
-- Littering took place at 16:36. No known witnesses.

-- german:
-- Der Diebstahl der CS50-Ente fand um 10:15 Uhr in der Bäckerei in der Humphrey Street statt.
-- Heute wurden drei Zeugen befragt, die zur Tatzeit anwesend waren - in jedem ihrer Gesprächsprotokolle wird die Bäckerei erwähnt.
-- Die Vermüllung fand um 16:36 Uhr statt. Keine Zeugen bekannt.


-------------------------------------------------------------------------------------------------------------------------------------------------
-- interviews

-- We know that three interviews were conducted and that the bakery was mentioned in all of them. So we look for the transcripts in the interviews table.
SELECT transcript
FROM interviews
WHERE day = '28' AND month = '07' AND year = '2023' AND transcript LIKE '%bakery%';

-- we got:
-- Sometime within ten minutes of the theft, I saw the thief get into a car in the bakery parking lot and drive away.
-- If you have security footage from the bakery parking lot, you might want to look for cars that left the parking lot in that time frame.                                                          |

-- I don't know the thief's name, but it was someone I recognized.
-- Earlier this morning, before I arrived at Emma's bakery, I was walking by the ATM on Leggett Street and saw the thief there withdrawing some money.                                                                                                 |

-- As the thief was leaving the bakery, they called someone who talked to them for less than a minute.
-- In the call, I heard the thief say that they were planning to take the earliest flight out of Fiftyville tomorrow.
-- The thief then asked the person on the other end of the phone to purchase the flight ticket.

-- important information from the interviews:
-- - within 10 minutes of the theft car in parking lot -> cameras
-- - early the same day at the ATM on Leggett Street the thief withdrew money -> atm
-- - after the robbery, the thief spoke on the phone for less than a minute
-- - the thief wants to take the earliest flight out of fiftyvill the day after the robbery -> flights
-- - other person on the phone should book flight


-- german:
-- Irgendwann innerhalb von zehn Minuten nach dem Diebstahl sah ich, wie der Dieb auf dem Parkplatz der Bäckerei in ein Auto stieg und wegfuhr.
-- Wenn Sie Sicherheitsvideos vom Parkplatz der Bäckerei haben, können Sie nach Autos suchen, die den Parkplatz in diesem Zeitraum verlassen haben.                                                          |

-- Ich kenne den Namen des Diebes nicht, aber es war jemand, den ich erkannt habe.
-- Heute früh, bevor ich in Emmas Bäckerei ankam, ging ich am Geldautomaten in der Leggett Street vorbei und sah den Dieb dort Geld abheben.                                                                                                 |

-- Als der Dieb die Bäckerei verließ, rief er jemanden an, der weniger als eine Minute lang mit ihm sprach.
-- In dem Gespräch hörte ich den Dieb sagen, dass er morgen den frühesten Flug aus Fiftyville nehmen wolle.
-- Der Dieb bat dann die Person am anderen Ende des Telefons, das Flugticket zu kaufen.

-- wichtige Informationen aus den Interviews:
-- - innerhalb von 10 Minuten nach dem diebstahl auto am parkplatz -> kameras
-- - früh am selben tag am geldautomaten in der Leggett Street hob der dieb geld ab -> atm
-- - nach dem überfall sprach der dieb am telefon weniger als eine minute
-- - dieb will den tag nach dem überfall den frühsten flug aus fiftyvill nehmen -> flüge
-- - andere person am telefon soll flug buchen


-------------------------------------------------------------------------------------------------------------------------------------------------
-- license_plate

-- We know that within 10 minutes of the theft the thief left the parking lot in a car.
SELECT hour, minute, license_plate, activity
FROM bakery_security_logs
WHERE day = '28' AND month = '07' AND year = '2023' AND hour = '10' AND minute >= '15' AND minute <= 25;

+------+--------+---------------+----------+
| hour | minute | license_plate | activity |
+------+--------+---------------+----------+
| 10   | 16     | 5P2BI95       | exit     |
| 10   | 18     | 94KL13X       | exit     |
| 10   | 18     | 6P58WS2       | exit     |
| 10   | 19     | 4328GD8       | exit     |
| 10   | 20     | G412CB7       | exit     |
| 10   | 21     | L93JTIZ       | exit     |
| 10   | 23     | 322W7JE       | exit     |
| 10   | 23     | 0NTHK55       | exit     |
+------+--------+---------------+----------+

-- Now we search for the personal darts via the license plates in the table people.
SELECT id, name, phone_number, passport_number, people.license_plate
FROM people
JOIN (
    SELECT license_plate
    FROM bakery_security_logs
    WHERE day = '28' AND month = '07' AND year = '2023' AND hour = '10' AND minute >= '15' AND minute <= '25'
) AS b ON people.license_plate = b.license_plate;

+--------+---------+----------------+-----------------+---------------+
|   id   |  name   |  phone_number  | passport_number | license_plate |
+--------+---------+----------------+-----------------+---------------+
| 221103 | Vanessa | (725) 555-4692 | 2963008352      | 5P2BI95       |
| 686048 | Bruce   | (367) 555-5533 | 5773159633      | 94KL13X       |
| 243696 | Barry   | (301) 555-4174 | 7526138472      | 6P58WS2       |
| 467400 | Luca    | (389) 555-5198 | 8496433585      | 4328GD8       |
| 398010 | Sofia   | (130) 555-0289 | 1695452385      | G412CB7       |
| 396669 | Iman    | (829) 555-5269 | 7049073643      | L93JTIZ       |
| 514354 | Diana   | (770) 555-1861 | 3592750733      | 322W7JE       |
| 560886 | Kelsey  | (499) 555-9472 | 8294398571      | 0NTHK55       |
+--------+---------+----------------+-----------------+---------------+

-- It must be one of these 8 people.

-------------------------------------------------------------------------------------------------------------------------------------------------
-- atm

-- We know that the thief was at the Leggett Street ATM in the morning.
SELECT account_number, transaction_type, amount
FROM atm_transactions
WHERE day = '28' AND month = '07' AND year = '2023' AND atm_location = 'Leggett Street';

+----------------+------------------+--------+
| account_number | transaction_type | amount |
+----------------+------------------+--------+
| 28500762       | withdraw         | 48     |
| 28296815       | withdraw         | 20     |
| 76054385       | withdraw         | 60     |
| 49610011       | withdraw         | 50     |
| 16153065       | withdraw         | 80     |
| 86363979       | deposit          | 10     |
| 25506511       | withdraw         | 20     |
| 81061156       | withdraw         | 30     |
| 26013199       | withdraw         | 35     |
+----------------+------------------+--------+

-- Now we are looking for the names of the people at the atm.
SELECT atm_transactions.account_number, people.id, people.name, people.phone_number, people.passport_number, people.license_plate
FROM atm_transactions
JOIN bank_accounts ON atm_transactions.account_number = bank_accounts.account_number
JOIN people ON bank_accounts.person_id = people.id
WHERE day = '28' AND month = '07' AND year = '2023' AND atm_location = 'Leggett Street';

+----------------+--------+---------+----------------+-----------------+---------------+
| account_number |   id   |  name   |  phone_number  | passport_number | license_plate |
+----------------+--------+---------+----------------+-----------------+---------------+
| 49610011       | 686048 | Bruce   | (367) 555-5533 | 5773159633      | 94KL13X       |
| 86363979       | 948985 | Kaelyn  | (098) 555-1164 | 8304650265      | I449449       |
| 26013199       | 514354 | Diana   | (770) 555-1861 | 3592750733      | 322W7JE       |
| 16153065       | 458378 | Brooke  | (122) 555-4581 | 4408372428      | QX4YZN3       |
| 28296815       | 395717 | Kenny   | (826) 555-1652 | 9878712108      | 30G67EN       |
| 25506511       | 396669 | Iman    | (829) 555-5269 | 7049073643      | L93JTIZ       |
| 28500762       | 467400 | Luca    | (389) 555-5198 | 8496433585      | 4328GD8       |
| 76054385       | 449774 | Taylor  | (286) 555-6063 | 1988161715      | 1106N58       |
| 81061156       | 438727 | Benista | (338) 555-6650 | 9586786673      | 8X428L0       |
+----------------+--------+---------+----------------+-----------------+---------------+


-- According to the license plate and atm, it can only be the following persons:
+--------+---------+----------------+-----------------+---------------+
|   id   |  name   |  phone_number  | passport_number | license_plate |
+--------+---------+----------------+-----------------+---------------+
| 686048 | Bruce   | (367) 555-5533 | 5773159633      | 94KL13X       |
| 467400 | Luca    | (389) 555-5198 | 8496433585      | 4328GD8       |
| 396669 | Iman    | (829) 555-5269 | 7049073643      | L93JTIZ       |
| 514354 | Diana   | (770) 555-1861 | 3592750733      | 322W7JE       |
+--------+---------+----------------+-----------------+---------------+


-------------------------------------------------------------------------------------------------------------------------------------------------
-- phone

-- We know that the thief spoke to someone on the phone for less than a minute that day.
SELECT caller, receiver FROM phone_calls WHERE day = '28' AND month = '07' AND year = '2023' AND duration < 60;

+----------------+----------------+
|     caller     |    receiver    |
+----------------+----------------+
| (130) 555-0289 | (996) 555-8899 |
| (499) 555-9472 | (892) 555-8872 |
| (367) 555-5533 | (375) 555-8161 |
| (499) 555-9472 | (717) 555-1342 |
| (286) 555-6063 | (676) 555-6554 |
| (770) 555-1861 | (725) 555-3243 |
| (031) 555-6622 | (910) 555-3251 |
| (826) 555-1652 | (066) 555-9701 |
| (338) 555-6650 | (704) 555-2131 |
+----------------+----------------+

-- After comparing the telephone numbers of the previous suspects, only the following people remain.
+----------------+----------------+
|     caller     |    receiver    |
+----------------+----------------+
| (367) 555-5533 | (375) 555-8161 | -> Bruce (caller)
| (770) 555-1861 | (725) 555-3243 | -> Diana (caller)
+----------------+----------------+
+--------+---------+----------------+-----------------+---------------+
|   id   |  name   |  phone_number  | passport_number | license_plate |
+--------+---------+----------------+-----------------+---------------+
| 686048 | Bruce   | (367) 555-5533 | 5773159633      | 94KL13X       |
| 514354 | Diana   | (770) 555-1861 | 3592750733      | 322W7JE       |
+--------+---------+----------------+-----------------+---------------+


-------------------------------------------------------------------------------------------------------------------------------------------------
-- earliest flight

-- We know that the thief wants to take the earliest flight out of town the next day.
SELECT id, hour, minute FROM flights
WHERE day = '29' AND month = '07' AND year = '2023' ORDER BY hour;

+----+------+--------+
| id | hour | minute |
+----+------+--------+
| 36 | 8    | 20     |
| 43 | 9    | 30     |
| 23 | 12   | 15     |
| 53 | 15   | 20     |
| 18 | 16   | 0      |
+----+------+--------+


-- Earliest flight at 8:20 with the id 36.


-------------------------------------------------------------------------------------------------------------------------------------------------
-- detect the thief

-- Of the remaining suspects, Bruce and Diana, we search the passenger list from froght 36 to see which of them has a ticket.
SELECT seat, people.name
FROM passengers
JOIN people ON people.passport_number = passengers.passport_number
WHERE flight_id = '36' AND people.passport_number = 3592750733 OR people.passport_number = 5773159633;

+------+-------+
| seat | name  |
+------+-------+
| 4A   | Bruce |
+------+-------+

-- Only Bruce is on the passenger list. The investigation that has taken place means that he is the thief.


-------------------------------------------------------------------------------------------------------------------------------------------------
-- catching the accomplice

+----------------+----------------+
|     caller     |    receiver    |
+----------------+----------------+
| (367) 555-5533 | (375) 555-8161 | -> Bruce (caller)
+----------------+----------------+

-- Since we have caught Bruce as a thief and through the past investigation of the phone call we can convict the accomplice.
SELECT name
FROM people
WHERE phone_number = '(375) 555-8161';

+-------+
| name  |
+-------+
| Robin |
+-------+

-- So Robin is the accomplice


-------------------------------------------------------------------------------------------------------------------------------------------------
-- city

-- We know that the flight id is 36 so we can find out the city via the flights and airports tables.
SELECT city
FROM airports
WHERE id = (
    SELECT destination_airport_id
    FROM flights
    WHERE id = '36'
);

+---------------+
|     city      |
+---------------+
| New York City |
+---------------+

-- So the thief has escaped to New York City.
