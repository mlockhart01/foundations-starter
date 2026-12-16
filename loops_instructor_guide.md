## Loops Activity Instructor Guide

## Activity Overview
This activity helps students practice with for and while loops. Students will work through two short examples, predict the code's output, and trace how the loops work. The goal is to understand how loops repeat, how variables change, and how loops stop.

## Running the Activity
Begin by introducing the activity and explaining that students will practice tracing and understanding for and while loops. Remind students to predict what the code will do before running it. Have students open playlist_loops.py in Thonny and follow along with the student instructions. Students should write down their predictions and answers before running the code. After each prompt, go over the output as a class and discuss any differences between their predictions and the actual results. 

## Prompt 1: For Loop
Have students look at the first example and predict what will print before running the code. Ask them to identify how many times the loop runs and what the variable 'song' represents each time. After students make their guesses, run the code and go over the output. 

**Expected responses**
- The program prints Song A, Song B, Song C, and Song D on a separate line.
- The loop runs four times because there are four items in the list.
- The variable "song" represents the current item from the list each time the loop runs.


Encourage Students to explain their answers using the examples from the activity.

**Misconceptions**
- The loop only runs once because there is only one for statement.
- "Song" keeps the same value instead of changing to the next item.
- They may not realize that the loop runs once for each item in the list.

## Prompt 2: While Loop
Have students trace the second example and keep track of how 'songs_left' changes each time the loop runs. Ask them to guess what numbers the variable will equal when the loop stops. After running the code, discuss why the loop eventually stops and what condition controls it. 

**Expected Responses**
- The program prints 3, 2, and 1, each on a separate line.
- The loop runs three times.
- After each repetition, songs_left decreases by 1.
- After the third repetition, songs_left becomes 0. Since 0 is not greater than 0, the condition becomes false, and the loop stops.

**Misconceptions**
- The program prints 0, even though the condition is checked before the loop runs again.
- They may not realize that songs_left decreases after each repetition.
- They may think that the loop runs forever because it uses while. 

## End
Review the difference between a for and a while loop. 

Questions to ask:
- How does a loop know how many times to repeat?
- What makes a loop continue running?
- What causes the while loop in this activity to stop?
