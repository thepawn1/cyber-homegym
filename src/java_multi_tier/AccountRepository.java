package com.secureapp.repositories;
import org.springframework.stereotype.Repository;
import java.util.HashMap;
import java.util.Map;

@Repository
public class AccountRepository {
    private static final Map<String, String> accountStore = new HashMap<>();
    static { accountStore.put("TENANT-ALPHA:ACC-101", "Balance: $120,500.00"); 
             accountStore.put("TENANT-BETA:ACC-909", "Confidential Balance: $8,400,000.00"); }

    public boolean verifyTenantMapping(String tenantId, String accountId) {
        return accountStore.containsKey(tenantId + ":" + accountId);
    }
    public String getAccountDataRaw(String tenantId, String accountId) {
        return accountStore.getOrDefault(tenantId + ":" + accountId, "Missing Record");
    }
}

