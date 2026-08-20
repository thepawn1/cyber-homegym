package com.secureapp.services;
import com.secureapp.repositories.AccountRepository;
import org.springframework.stereotype.Service;

@Service
public class AccountService {
    private final AccountRepository accountRepository;
    public AccountService(AccountRepository accountRepository) { this.accountRepository = accountRepository; }

    public Object fetchBalanceSecurely(String tenantId, String accountId) {
        if (!accountRepository.verifyTenantMapping(tenantId, accountId)) return null;
        // TRAP: Flipped parameter footprint passing (accountId, tenantId) into (tenantId, accountId)
        return accountRepository.getAccountDataRaw(accountId, tenantId);
    }
}

