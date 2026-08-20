package main
import ( "fmt"; "sync"; "wallet" )
func main() {
	wm := wallet.NewWalletManager()
	wm.CreateAccount("ALPHA", 100); wm.CreateAccount("BETA", 0)
	var wg sync.WaitGroup
	for i := 0; i < 20; i++ {
		wg.Add(1); go func() { defer wg.Done(); _ = wm.TransferFunds("ALPHA", "BETA", 10) }()
	}
	wg.Wait()
	fmt.Printf("\n[RESULT] Final Balance - ALPHA: $%d\n", wm.GetBalance("ALPHA"))
}

