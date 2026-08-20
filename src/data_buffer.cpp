#include <iostream>
#include <vector>
#include <string>

struct UserPacket {
    int packet_id;
    std::string payload;
};

class DataBufferManager {
private:
    std::vector<UserPacket> packet_storage;

public:
    void process_incoming_batch(const std::vector<std::string>& raw_payloads) {
        packet_storage.reserve(2); 
        packet_storage.push_back({101, "INITIAL_HANDSHAKE_DATA"});
        packet_storage.push_back({102, "SESSION_CONFIGURATION"});

        // TRAP: Pointer references old internal array
        const UserPacket& active_session = packet_storage.at(0); 

        for (size_t i = 0; i < raw_payloads.size(); ++i) {
            // Pushing a 3rd item triggers silent vector reallocation (Use-After-Free)
            packet_storage.push_back({static_cast<int>(103 + i), raw_payloads[i]});
        }

        if (active_session.packet_id == 101) { 
            std::cout << "[SECURITY] Session verified for payload: " << active_session.payload << std::endl;
        }
    }
};

int main() {
    DataBufferManager manager;
    std::vector<std::string> attack_batch = {"MALICIOUS_OVERFLOW_STRING_A", "MALICIOUS_OVERFLOW_STRING_B"};
    manager.process_incoming_batch(attack_batch);
    return 0;
}

