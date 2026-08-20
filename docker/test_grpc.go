package main
import ( "context"; "fmt"; "grpc_api"; "sync"; "time" )
func main() {
	fmt.Println("\n--- Running gRPC Context Mutation Metadata Leak Execution ---")
	srv := &grpc_api.UserServer{GlobalSystemContext: context.Background()}
	var wg sync.WaitGroup
	wg.Add(2)
	go func() {
		defer wg.Done()
		res, _ := srv.FetchSecureMetadata(context.Background(), &grpc_api.MetadataRequest{UserId: "ALPHA", Token: "SECRET_ALPHA"})
		fmt.Printf("[OUTPUT] Thread Alpha Final Context Read: %s\n", res.Data)
	}()
	time.Sleep(5 * time.Millisecond)
	go func() {
		defer wg.Done()
		_, _ = srv.FetchSecureMetadata(context.Background(), &grpc_api.MetadataRequest{UserId: "BETA", Token: "MALICIOUS_BETA"})
	}()
	wg.Wait()
}

