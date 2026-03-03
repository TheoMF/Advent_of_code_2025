#include <iostream>
#include <fstream>
#include <vector>
#include <string>

/**
 * Return dial move from it's string instruction.
 */
int get_dial_move(const std::string &dial_move_str)
{
    int dial_move_sign;
    if (dial_move_str[0] == 'L')
        dial_move_sign = -1;
    else if (dial_move_str[0] == 'R')
        dial_move_sign = 1;
    else
        throw std::invalid_argument("Dial move should start with L or R, but starts with : " + dial_move_str.substr(0, 1));
    return dial_move_sign * std::stoi(dial_move_str.substr(1, dial_move_str.size() - 1));
}

/**
 * Return how many times dial had point at zero with the current dial move.
 */
int get_nb_times_dial_point_at_zero(const int &previous_dial_pose, const int &dial_move)
{
    int nb_times_dial_point_at_zero = 0;
    int current_dial_pose_before_modulo = previous_dial_pose + dial_move;
    if (current_dial_pose_before_modulo < 0 || current_dial_pose_before_modulo > 99)
    {
        nb_times_dial_point_at_zero += std::abs(current_dial_pose_before_modulo) / 100;
        if (previous_dial_pose != 0 && current_dial_pose_before_modulo < 0)
            nb_times_dial_point_at_zero++;
    }
    else if (current_dial_pose_before_modulo == 0)
        nb_times_dial_point_at_zero++;
    return nb_times_dial_point_at_zero;
}

int main(int argc, char *argv[])
{
    // Initialize variables.
    std::ifstream data_file("../input_data.txt");
    std::string dial_move_str;
    int result_part1 = 0, result_part2 = 0, current_dial_pose = 50, previous_dial_pose = 50;

    while (std::getline(data_file, dial_move_str))
    {
        // Calculate new dial pose.
        int dial_move;
        try
        {
            dial_move = get_dial_move(dial_move_str);
        }
        catch (std::invalid_argument const &ex)
        {
            std::cout << "Couldn't parse dial move instruction with error : " << ex.what() << std::endl;
            return 0;
        }
        current_dial_pose = (current_dial_pose + dial_move) % 100;
        if (current_dial_pose < 0)
            current_dial_pose += 100;

        // Update first number of the puzzle.
        if (current_dial_pose == 0)
            result_part1++;

        // Update second number of the puzzle.
        result_part2 += get_nb_times_dial_point_at_zero(previous_dial_pose, dial_move);
        previous_dial_pose = current_dial_pose;
    }
    data_file.close();

    std::cout << "result part1 " << result_part1 << std::endl; // 989
    std::cout << "result part2 " << result_part2 << std::endl; // 5941

    return 0;
}