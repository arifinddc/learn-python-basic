kendaraan = ['motor', 'mobil', 'helikopter', 'pesawat']
kendaraan.sort()

print(kendaraan)

"""
Anda bisa menggunakan fungsi sort() untuk mengurutkan angka atau urutan huruf.

Output:
 ['helikopter', 'mobil', 'motor', 'pesawat']
"""


kendaraan = ['motor', 'mobil', 'helikopter', 'pesawat']
kendaraan.sort(reverse=True)

print(kendaraan)

"""
Output:
 ['pesawat', 'motor', 'mobil', 'helikopter']

"""

kendaraan = ['motor', 'mobil', 'helikopter', 'Pesawat']
kendaraan.sort()

print(kendaraan)

"""
Output:
['Pesawat', 'helikopter', 'mobil', 'motor']
"""

urutan = ['Dicoding', 1, 2, 'Indonesia', 3]
urutan.sort()

print(urutan)

"""
Output:
TypeError: '<' not supported between instances of 'int' and 'str'
"""