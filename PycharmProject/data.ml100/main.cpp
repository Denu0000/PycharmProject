#include <iostream>
#include <vector>
#include <algorithm>
#include <random>
#include <map>

//---- Some utilities
using iter = std::vector<int>::iterator;
using RNG = std::default_random_engine;
void print(std::vector<int> vec){
    std::for_each(vec.begin(), vec.end(), [](auto a){ std::cout << a << " ";});
    std::cout << std::endl;
}

//---- Actual functions

std::vector<int> intsFromZeroTo(int N){
    std::vector<int> ints;
    for ( int i = 0; i < N ; i++){
        ints.push_back(i);
    }
    return ints;
}

int min(std::vector<int> vec){
    if ( vec.empty() ){ return 0;}
    if ( std::is_sorted(vec.begin(), vec.end()) ){
        return vec[0];
    } else {
        std::sort(vec.begin(), vec.end());
        return vec[0];
    }
}

std::map<int, int> cumulative_sums(std::vector<int> v) {
    std::map<int,int> sums;
    for (unsigned int i=0; i<v.size(); ++i) {
        if (sums.empty())
        { sums.at(v[i]) = v[i]; }
        else
        { sums.at(v[i]) = sums.at(v[i-1]) + v[i]; }
    }
    return sums;
}

void randomized_3part_quicksort(iter begin, iter end, RNG rng)
{
    if(begin == end) return;
    std::shuffle(begin, end, rng);
    auto pivot = *(begin + (end - begin)/2);
    iter middle1 = std::partition(begin, end,
                                  [pivot](int val){ return val < pivot; });
    iter middle2 = std::partition(middle1, end,
                                  [pivot](int val){ return !(pivot < val); });
    std::cout << &begin << " " << middle1 - begin << " " << middle2 - begin << " " << end - begin  << std::endl;
    randomized_3part_quicksort(begin, middle1, rng);
    randomized_3part_quicksort(middle2, end, rng);
}

int main()
{
    auto vec = intsFromZeroTo(10);
    print(vec);
    auto rng = std::default_random_engine {};
    std::shuffle(vec.begin(), vec.end(), rng);
    std::cout << min(vec) << std::endl;
    print(vec);
    randomized_3part_quicksort(vec.begin(), vec.end(), rng);
    print(vec);
}
