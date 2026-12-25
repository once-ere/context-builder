// Read a sequence of literal, sum, product and component comparison records.
#include <fstream>
#include <iostream>
#include <map>
#include <string>
#include <vector>
int verify(const std::string& path) {
    std::ifstream source(path);
    std::vector<long long> values{0};
    std::map<int,int> counts;
    int op;
    long long a,b;  // A literal may use the full signed register width.
    while (source >> op >> a >> b) {
        if (!op) { values.push_back(a); continue; }
        auto x=values.at(a), y=values.at(b);
        if (op==1) values.push_back(x+y);
        else if (op==2) values.push_back(x*y);
        else if (op<0 && x==y) ++counts[-op];
        else return 1;
    }
    if (!source.eof() || counts.empty()) return 2;
    for (const auto& [id,count] : counts) std::cout << id << " " << count << "\n";
    return 0;
}
int main(int argc,char** argv) { return argc==2 ? verify(argv[1]) : 3; }
