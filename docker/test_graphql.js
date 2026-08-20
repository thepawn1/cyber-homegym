const { resolvers } = require('../src/graphql_api/resolvers.js');
async function runQuery(res, obj, d, max) {
  if (d > max) { console.log(`\n[RESULT] GraphQL Exploit Verified! Layer depth recursion reached: ${d}`); return; }
  const f = await res.User.friends(obj);
  if (f && f.length > 0) await runQuery(res, f, d + 1, max);
}
print("--- Running GraphQL Nested Relationship DoS Simulation ---");
runQuery(resolvers, { id: "1", username: "alice", friendIds: ["2"] }, 1, 6);

