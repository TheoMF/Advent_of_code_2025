#include <algorithm>
#include <cmath>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

struct Digit {
  int value, idx;
};

/**
 * Return digit with highest value in a subpart of a bank.
 */
Digit get_highest_digit(const std::vector<int> &bank, const int &bank_start_idx, const int &bank_end_idx) {
  std::vector<int>::const_iterator digit_it =
      std::max_element(bank.begin() + bank_start_idx, bank.begin() + bank_end_idx);
  int digit_idx = std::distance(bank.begin(), digit_it);
  int digit_value = bank[digit_idx];
  return Digit{digit_value, digit_idx};
}

/**
 * Return max joltage of a bank with a chosen number of digits.
 */
long get_bank_max_joltage(const std::vector<int> &bank, const int &nb_digits) {
  long bank_max_joltage = 0;
  int bank_start_idx = 0;
  for (int digit_idx = 0; digit_idx < nb_digits; digit_idx++) {
    int nb_remaining_digits = nb_digits - digit_idx - 1;
    Digit digit = get_highest_digit(bank, bank_start_idx, bank.size() - nb_remaining_digits);
    bank_max_joltage += digit.value * std::pow(10, nb_remaining_digits);
    bank_start_idx = digit.idx + 1;
  }
  return bank_max_joltage;
}

int main(int argc, char *argv[]) {
  // initialize variables
  std::ifstream data_file("../input_data.txt");
  std::string bank_str;
  long result_part1 = 0, result_part2 = 0;

  while (std::getline(data_file, bank_str)) {
    // Parse bank string input to convert it to an std::vector.
    std::vector<int> bank;
    for (char joltage : bank_str)
      bank.push_back(joltage - '0');

    // Update puzzle numbers.
    result_part1 += get_bank_max_joltage(bank, 2);
    result_part2 += get_bank_max_joltage(bank, 12);
  }
  data_file.close();

  std::cout << "result part1 " << result_part1 << std::endl; // 17158
  std::cout << "result part2 " << result_part2 << std::endl; // 170449335646486

  return 0;
}