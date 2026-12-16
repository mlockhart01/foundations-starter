#Playlist Functions Homework -- Answers

#Songs Information
song1 = "Just Dance"
song2 = "Saturn"
song3 = "From the Start"

length1 = 4
length2 = 3
length3 = 3

#Task 2: Song Information
def show_song(song_name, song_length):
    """Prints the name and length of a song."""
    print ("Song:", song_name)
    print ("Length:", song_length, "minutes")
    
#Displays the three songs in the playlist 
show_song(song1, length1)
show_song(song2, length2)
show_song(song3, length3)

#Task 2: Total Playlist Length
def total_playlist_length (song1, song2, song3):
    """Calculates and returns the total length of the three songs."""
    total = song1 + song2 + song3
    return total

#Calculates the total playlist length 
playlist_total = total_playlist_length (length1, length2, length3)
print ("Total playlist length:", playlist_total, "minutes")

#Task 3: Average Song Length
def average_song_length(total_length, number_of_songs):
    """Calculates and returns the average length of a song."""
    average = total_length / number_of_songs
    return average

#Calculates the average song length 
playlist_average = average_song_length(playlist_total, 3)
print ("Average song length:", playlist_average, "minutes")
