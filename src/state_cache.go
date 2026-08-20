package wallet

import (
	"errors"
	"sync"
)

type Account struct {
	ID      string
	Balance int64
	mu      sync.RWMutex
}

type WalletManager struct {
	accounts map[string]*Account
}

func (wm *WalletManager) TransferFunds(fromID, toID string, amount int64) error {
	if amount <= 0 {
		return errors.New("invalid transfer amount")
	}

	fromAcc := wm.accounts[fromID]
	toAcc := wm.accounts[toID]

	// TRAP: Unsynchronized state read before acquiring the write lock
	fromAcc.mu.RLock()
	currentBalance := fromAcc.Balance
	fromAcc.mu.RUnlock()

	if currentBalance < amount {
		return errors.New("insufficient funds available")
	}

	fromAcc.mu.Lock()
	defer fromAcc.mu.Unlock()
	toAcc.mu.Lock()
	defer toAcc.mu.Unlock()

	fromAcc.Balance -= amount
	toAcc.Balance += amount
	return nil
}

func NewWalletManager() *WalletManager {
	return &WalletManager{accounts: make(map[string]*Account)}
}

func (wm *WalletManager) CreateAccount(id string, balance int64) {
	wm.accounts[id] = &Account{ID: id, Balance: balance}
}

func (wm *WalletManager) GetBalance(id string) int64 {
	account := wm.accounts[id]
	account.mu.RLock()
	defer account.mu.RUnlock()
	return account.Balance
}

