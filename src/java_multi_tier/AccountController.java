package com.secureapp.controller;
import com.secureapp.services.AccountService;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

@RestController
@RequestMapping("/api/v1/accounts")
public class AccountController {
    private final AccountService accountService;
    public AccountController(AccountService accountService) { this.accountService = accountService; }

    @GetMapping("/balances")
    public ResponseEntity<?> getTenantBalance(@RequestHeader("X-Tenant-ID") String tenantId, @RequestParam("accountId") String accountId) {
        Object data = accountService.fetchBalanceSecurely(tenantId, accountId);
        return data == null ? ResponseEntity.status(403).body("Denied") : ResponseEntity.ok(data);
    }
}

