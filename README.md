# Casual Rider vs Members
## Question 
How do casual riders and members use bikes differently?

## Cleaning
I combined Divvy 2019 Q1 and 2020 Q1 data in python.
I created ride_length_min and day_of_week.
I removed rides with ride length <= 0 and trips at HQ QR.

## Findings
1. Members ride more often: 720,313 rides vs 71,433 casual rides.
    But casual riders ride longer: median 22.1 vs 8.5 minutes.

    ![Median ride length](median_ride_length.png)

2. Casual riders ride more on Saturday and Sunday.
    Member rides more from Monday to Friday.

    ![Rides by day](Rides_by_Day.png)

3. The top casual station is Streeter Dr & Grand Ave, near leisure areas.
    The top member station is Canal St & Adams St, near downtown.

## Recommendations
1. Offer a weekend membership trial.
2. Advertise at popular casual stations.
3. Offer a group or family discount,for example buy five membership and get one free.
4. Show frequent casual riders how much they can save with membership.

## Conclusion
Member use bikes for short weekly trips. Casual riders use bikes for longer weekend leisure trips. Merketing should focus on weekend and group offers.

