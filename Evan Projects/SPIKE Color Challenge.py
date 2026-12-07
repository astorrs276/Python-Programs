"""from hub import port, light_matrix
import color_sensor
import color
import runloop
import random
import time

'''
random number 1-5
use color sensor to scan for certain color based on number
then generate new random number
stop after a certain amount of time - 1 min
count number of scans made
color sensor in port a
'''

# Global variables, these are things you can change to alter your experience dynamically
COLORS = [color.RED, color.YELLOW, color.GREEN, color.BLUE] # list of the colors you're looking for
DURATION = 60 # length of time you have in seconds

# Main function
async def main():
    # Variables to track the total colors counted and the time to end the program
    count = 0
    end = time.time() + DURATION

    # Loop until you run out of time
    while time.time() < end:
        # Select the color, and wait until you find the correct color
        selected_number = random.randint(0, len(COLORS) - 1)
        current_color = COLORS[selected_number]
        # light_matrix.write(current_color.__name__[0].upper())
        while color_sensor.color(port.A) != current_color:
            await runloop.sleep_ms(5)
        light_matrix.write("FOUND")
        count += 1

    # Print the number you got
    await light_matrix.write(str(count))

# Call the main function
runloop.run(main())
"""