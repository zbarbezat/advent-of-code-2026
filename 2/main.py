'''
advent of code
12/02/2026

janky but done!
'''

from pathlib import Path

def read_input():
    script_dir = Path(__file__).parent
    file_path = script_dir / "input.txt"

    with open(file_path, 'r') as file:
        content = file.read()

    return content.strip('\n')

def waypoint_splitter(current_waypoint, next_waypoint):
    print('the next waypoint is: ', next_waypoint)
    print('our starting waypoint list is: ', current_waypoint)
    waypoint_list = current_waypoint
    count = 0
    pos = 0

    while True:
        print("current waypoint list is: ", waypoint_list)
        if waypoint_list[0] == next_waypoint and count != 0:
            print(waypoint_list)
            return waypoint_list, count
        else:
            waypoint_list.append(waypoint_list.pop(pos))
            print(waypoint_list)
            count = count + 1

def find_max(instructions, waypoints):
    '''
    2. increment by 6 for each item (skipping the idea of just adding the last index of the updated waypoint list)
    3. remove that item from instructions .
    4. repeat but using value of last index in updated waypoint list
    '''
    new_instructions = []

    while instructions:
        new_instructions.extend([waypoints[0]] * instructions.count(waypoints[0]))
        instructions = [x for x in instructions if x != waypoints[0]]
        # find next highest value in instructions. add to count and remove item from instructions.
        # repeat with updated waypoint list
        for c in reversed(waypoints):
            if c in instructions:
                new_start = waypoints.pop(waypoints.index(c))
                waypoints = [new_start] + waypoints
                break
            else:
                new_start = waypoints.pop(waypoints.index(c))
                waypoints = [new_start] + waypoints

    print(new_instructions)
    return(new_instructions)            

def main():
    '''
    robot is following instructions
    '''

    instructions = read_input()

    waypoints = list('roygbv')
    count = 0

    for i in instructions:
        waypoints, addition = waypoint_splitter(waypoints, i)
        count = count + addition

    print(count)

    new_instructions = find_max(instructions, waypoints)
    max_count = 0

    waypoints = list('roygbv')

    for i in new_instructions:
        waypoints, addition = waypoint_splitter(waypoints, i)
        max_count = max_count + addition

    print(max_count)


if __name__ == "__main__":
    main()