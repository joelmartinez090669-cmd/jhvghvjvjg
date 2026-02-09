songs = ["bohemia rhapsody" , "imagine" , "hotel california" , "staimay to heaven" ]
lenghts = [5.9 , 3.1 , 6.3 , 8.0]
artits = ["Queen" , "John lennon" , "Eagles" , "Led Zeppelin"]

total_time = 0
song_number = 1 


print(" === DAY PLAYLIST ===")

for i in range ( len ( songs ) ):
    total_time = total_time + lenghts[i]
    print(f"{ song_number }. { songs[ i ]} - { artits [ i ]} ({ lenghts [ i ]}) min")

    song_number= song_number + 1
print("==================================")
print(f"Duracion total: {total_time} minutos")
print(f"Esos son {total_time/60}- horas")
