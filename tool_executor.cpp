#include <iostream>
#include <cstdio>
#include <memory>
#include <string>
#include <vector>

std::string runCommand(const std::string& command) {
    std::string result;
    char buffer[128];
    std::shared_ptr<FILE> pipe(popen(command.c_str(), "r"), pclose);
    if (!pipe) return "Error: Failed to run command.\n";
    while (fgets(buffer, sizeof(buffer), pipe.get()) != nullptr) {
        result += buffer;
    }
    return result;
}

int main(int argc, char* argv[]) {
    if (argc < 3) {
        std::cerr << "Usage: ./tool_executor <tool> <target>\n";
        std::cerr << "Tools: nmap, whois, ping, dns\n";
        return 1;
    }

    std::string tool = argv[1];
    std::string target = argv[2];
    std::string output;

    if (tool == "nmap") {
        output = runCommand("nmap -sV " + target);
    } 
    else if (tool == "whois") {
        output = runCommand("whois " + target);
    } 
    else if (tool == "ping") {
        output = runCommand("ping -c 4 " + target);
    } 
    else if (tool == "dns") {
        output = runCommand("dig " + target + " +short");
    } 
    else {
        output = "Invalid tool selected.\n";
    }

    std::cout << output;
    return 0;
}
