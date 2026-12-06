def show_song(song_name, song_length):
    """Prints the name and length of a song"""
    print ("Song:", song_name)
    print ("Length:", song_length, "minutes")
    
#Displays the three songs in the playlist
show_song("Just Dance", 4)
show_song("Saturn", 3)
show_song("From the Start", 3)

def total_playlist_length (song1, song2, song3):
    """Calculates and returns the toal length of the three songs"""
    total = song1 + song2 + song3
    return total

#Calculates the total playlist length
playlist_total = total_playlist_length (4, 3, 3)
print ("Total playlist length:", playlist_total, "minutes")

def average_song_length(total_length, number_of_songs):
    """Calculates and returns the average length of a song"""
    average = total_length / number_of_songs
    return average

#Calculates the average song length
playlist_average = average_song_length(playlist_total, 3)
print ("Average song length:", playlist_average, "minutes")