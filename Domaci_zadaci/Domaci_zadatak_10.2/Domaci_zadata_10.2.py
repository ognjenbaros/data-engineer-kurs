import numpy as np


# 1. Sistem beleži broj aktivnih korisnika tokom 12 uzastopnih sati.
#     Potrebno je:
#     Prikazati broj korisnika za peti sat.
#     Prikazati broj korisnika za poslednja četiri sata.
#     Izračunati ukupan broj aktivnih korisnika kroz svih 12 sati.
#     Izračunati prosečan broj korisnika po satu.
#     Pronaći sat sa najvećim brojem korisnika.

hourly_active_users = np.random.default_rng(seed = 1).integers(low = 12000, high = 70000, size = 12)

print(f' 1.1 Number of active users in hour five was: {hourly_active_users[4]}.')
print(f' 1.2 Active users in the last four hours was: {hourly_active_users[-4:]}.')
print(f' 1.3 Total number of active users during the day was: {hourly_active_users.sum()}.')
print(f' 1.4 Average number of users per hour was: {hourly_active_users.mean()}.')
print(f' 1.5 Hour with the most concurent active users was hour {np.argmax(hourly_active_users) + 1}, with {hourly_active_users.max()} users.')


# Output:
#     1.1 Number of active users in hour five was: 14021.
#     1.2 Active users in the last four hours was: [26455 30086 62403 36552].
#     1.3 Total number of active users during the day was: 520683.
#     1.4 Average number of users per hour was: 43390.25.
#     1.5 Hour with the most concurent active users was hour 4, with 67126 users.


##--------------------------------------------------------------------------------------##


# 2. Sistem beleži CPU, RAM i disk usage za pet različitih servera.
# Redovi predstavljaju servere, a kolone CPU, RAM i disk usage.
# Potrebno je:
#     Prikazati dimenzije matrice.
#     Prikazati broj servera i broj metrika.
#     Izračunati prosečnu vrednost svake metrike.
#     Izračunati prosečnu potrošnju resursa za svaki server.
#     Pronaći server sa najvećom prosečnom potrošnjom resursa.

# Napomena: koristio sam AI da mi generiše matricu system_data

system_data = np.array([[45, 70, 60],
                     [60, 55, 45],
                     [30, 80, 90],
                     [75, 65, 30],
                     [50, 40, 75]])
                    
print(f' 2.1 Matrix dimension is: {system_data.ndim}')
servers, metrics = system_data.shape
print(f' 2.2 Number of servers: {servers}; Number of metrics: {metrics}')
CPU = np.mean(system_data, axis = 0)[0]
RAM = np.mean(system_data, axis = 0)[1]
disk_usage = np.mean(system_data, axis = 0)[2]
print(f' 2.3 Average CPU: {CPU}; Average RAM: {RAM}; Average disk_usage: {disk_usage}')
print(' 2.4')
for i in range(0,servers):
    print(f'    Server {i + 1} average resource usage: {np.mean(system_data, axis = 1)[i].round(3)}')

print(f' 2.5 Server {np.argmax((np.mean(system_data, axis = 1)))} had the highest average resource usage.')


# Output:
#     2.1 Matrix dimension is: 2
#     2.2 Number of servers: 5; Number of metrics: 3
#     2.3 Average CPU: 52.0; Average RAM: 62.0; Average disk_usage: 60.0
#     2.4
#         Server 1 average resource usage: 58.333
#         Server 2 average resource usage: 53.333
#         Server 3 average resource usage: 66.667
#         Server 4 average resource usage: 56.667
#         Server 5 average resource usage: 55.0
#     2.5 Server 2 had the highest average resource usage.


##--------------------------------------------------------------------------------------##


# 3. Sistem beleži vreme izvršavanja 15 različitih procesa u
# sekundama. Potrebno je:
#     Pronaći sve procese koji su trajali duže od 100 sekundi.
#     Pronaći procese koji su trajali između 40 i 100 sekundi.
#     Izbrojati procese koji su trajali kraće od 50 sekundi.
#     Pronaći indekse procesa koji su trajali duže od 100 sekundi.
#     Izračunati prosečno vreme izvršavanja svih procesa.

system_processes = np.random.uniform(low = 20., high = 200.0, size = 15).round(5)

#  system_processes =  [186.65687 143.4448  193.05651 129.91173 100.63743  35.5929 
#                        164.68024 167.74269 69.77089 163.83723 196.63746 143.44508 
#                        194.7909 110.9889 85.51318]

print(f' 3.1 Processes longer than 100sec are: {system_processes[system_processes > 100]}')
print(f' 3.2 Processes lasting between 40 and 100sec: {system_processes[(system_processes > 40) & (system_processes < 100)]}')
print(f' 3.3 Number of processes lasting less than 50sec: {len(system_processes[system_processes < 50])}')
print(f' 3.4 Indexes of processes lasting more than 100sec: {str(np.where(system_processes > 100)).split('(')[2].split(')')[0]}')

# Izrazito me je nerviralo što se array uvek ispisuje, pa sam sve pretvorio u string i uzeo iz njega samo niz

print(f' 3.5 Average process time: {system_processes.mean().round(5)}sec.')


# Output:
#     3.1 Processes longer than 100sec are: [186.65687 143.4448  193.05651 129.91173 100.63743 164.68024 167.74269
#     163.83723 196.63746 143.44508 194.7909  110.9889 ]
#     3.2 Processes lasting between 40 and 100sec: [69.77089 85.51318]
#     3.3 Number of processes lasting less than 50sec: 1
#     3.4 Indexes of processes lasting more than 100sec: [ 0,  1,  2,  3,  4,  6,  7,  9, 10, 11, 12, 13]
#     3.5 Average process time: 139.11379sec.


##--------------------------------------------------------------------------------------##


# 4. Prodavnica beleži prihode od četiri različite kategorije proizvoda tokom šest meseci.
# Redovi predstavljaju kategorije proizvoda, a kolone mesece.
# Potrebno je:
#     Izračunati ukupan prihod svake kategorije proizvoda.
#     Izračunati ukupan prihod za svaki mesec.
#     Pronaći kategoriju proizvoda sa najvećim ukupnim prihodom.
#     Pronaći mesec sa najvećim ukupnim prihodom.
#     Izračunati prosečan prihod po kategoriji proizvoda.
#     Izračunati prosečan mesečni prihod svih kategorija.

# Napomena: koristio sam AI da mi generiše matricu sales

sales = np.array([[120, 135, 150, 145, 160, 175], 
                  [ 80,  90,  85, 100, 110, 120], 
                  [200, 190, 210, 220, 230, 250],
                  [ 50,  60,  70,  65,  80,  90]])


print(' 4.1')
products, months = sales.shape
for i in range(products):
    print(f'    Product {i + 1} total sales: {np.sum(sales, axis = 1)[i]}')

print(' 4.2')
for i in range(months):
    print(f'    Total sales in month {i + 1}: {np.sum(sales, axis = 0)[i]}')

print(f' 4.3 Product {np.argmax(np.sum(sales, axis = 1)) +1} had the highest total sales in the past six months')

print(f' 4.4 Month {np.argmax(np.sum(sales, axis = 0)) +1} was the best for the business.')

print(' 4.5')
for i in range(products):
    print(f'    Average sales for product {i + 1} is {np.mean(sales, axis = 1)[i].round(2)}.')

print(' 4.6')
for i in range(months):
    print(f'    Average sales for month {i + 1} is {np.mean(sales, axis = 0)[i].round(2)}.')

# Output:
#     4.1
#         Product 1 total sales: 885
#         Product 2 total sales: 585
#         Product 3 total sales: 1300
#         Product 4 total sales: 415
#     4.2
#         Total sales in month 1: 450
#         Total sales in month 2: 475
#         Total sales in month 3: 515
#         Total sales in month 4: 530
#         Total sales in month 5: 580
#         Total sales in month 6: 635
#     4.3 Product 3 had the highest total sales in the past six months
#     4.4 Month 6 was the best for the business.
#     4.5
#         Average sales for product 1 is 147.5.
#         Average sales for product 2 is 97.5.
#         Average sales for product 3 is 216.67.
#         Average sales for product 4 is 69.17.
#     4.6
#         Average sales for month 1 is 112.5.
#         Average sales for month 2 is 118.75.
#         Average sales for month 3 is 128.75.
#         Average sales for month 4 is 132.5.
#         Average sales for month 5 is 145.0.
#         Average sales for month 6 is 158.75.


##--------------------------------------------------------------------------------------##


# 5. Sistem beleži prosečne dnevne temperature tokom 15 dana. Neki
# podaci nedostaju ili nisu validni.
# Validna temperatura mora biti između -20 i 50 stepeni.
# Potrebno je:
#     Identifikovati nedostajuće vrednosti.
#     Identifikovati nevalidne temperature (vrednosti manje od -20 ili
#     veće od 50).
#     Pronaći indekse nevalidnih vrednosti.
#     Izračunati broj nedostajućih i nevalidnih vrednosti.
#     Izračunati procenat nevalidnih i nedostajućih zapisa zajedno.
#     Kreirati novi niz koji sadrži samo validne temperature.
#     Izračunati prosečnu temperaturu bez nedostajućih i nevalidnih
#     vrednosti.


temperatures = np.array([53.4, 21.9, np.nan, -23.7, -8.7, np.nan, 14.7, -9.1, -25.9, 15.9, -16.9, 20.2, np.nan, -15.2, 33.1])


unavailable_temperatures = temperatures[np.isnan(temperatures)]
print(f' 5.1 There are {len(unavailable_temperatures)} unavailable temperatures in our data.')

invalid_temperatures = temperatures[(temperatures < -20) | (temperatures > 50)]
print(f' 5.2 There are {len(invalid_temperatures)} invalid temperatures in our data.')

invalid_temperatures_index, = np.where((temperatures < -20) | (temperatures > 50))
print(f' 5.3 Indexes of our invalid temperature entries are: {invalid_temperatures_index}.')

spoiled_data = len(unavailable_temperatures) + len(invalid_temperatures)
print(f' 5.4 In total, there are {spoiled_data} spoiled data entries in our data.')

spoiled_data_precentage = 100 * spoiled_data / len(temperatures)
print(f' 5.5 That means that {spoiled_data_precentage}% of our data is spoiled.')

correct_temperatures = temperatures[(temperatures >= -20) & (temperatures <= 50) & (temperatures != np.nan)]
print(f' 5.6 Our valid temperatures are: {correct_temperatures}')

average_temperature = correct_temperatures.mean().round(2)
print(f' 5.7 Average temperature is {average_temperature} degrees Celsius.')


# Output:
#     5.1 There are 3 unavailable temperatures in our data.
#     5.2 There are 3 invalid temperatures in our data.
#     5.3 Indexes of our invalid temperature entries are: [0 3 8].
#     5.4 In total, there are 6 spoiled data entries in our data.
#     5.5 That means that 40.0% of our data is spoiled.
#     5.6 Our valid temperatures are: [ 21.9  -8.7  14.7  -9.1  15.9 -16.9  20.2 -15.2  33.1]
#     5.7 Average temperature is 6.21 degrees Celsius.