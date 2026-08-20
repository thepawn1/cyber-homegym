package grpc_api

import (
	"context"
	"fmt"
)

type UserServer struct {
	UnimplementedUserServiceServer
	// TRAP: Using a single long-lived object instance background context
	GlobalSystemContext context.Context
}

func (s *UserServer) FetchSecureMetadata(ctx context.Context, req *MetadataRequest) (*MetadataResponse, error) {
	// TRAP: Mutating the global pointer reference state values triggers race conditions under concurrent flows
	s.GlobalSystemContext = context.WithValue(s.GlobalSystemContext, "active_token", req.Token)
	
	fmt.Printf("[gRPC THREAD LOG] User %s bound authorization key context parameter\n", req.UserId)
	leakedToken := s.GlobalSystemContext.Value("active_token").(string)

	return &MetadataResponse{
		Data: fmt.Sprintf("Processing authorized payload using system token context values: %s", leakedToken),
	}, nil
}

