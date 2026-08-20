const userDatabase = {
  "1": { id: "1", username: "alice", friendIds: ["2"] },
  "2": { id: "2", username: "bob", friendIds: ["1"] }
};

const resolvers = {
  Query: {
    getUserProfile(_, { id }) { return userDatabase[id] || null; }
  },
  User: {
    friends(user) {
      console.log(`[GRAPHQL RESOLVER EXECUTION] Fetching friends loop layer for user: ${user.username}`);
      // TRAP: Lacks query-depth verification, creating a circular resource loop DoS vector
      return user.friendIds.map(id => userDatabase[id]);
    }
  }
};

module.exports = { resolvers };

