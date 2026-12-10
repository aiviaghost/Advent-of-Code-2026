#include <bits/stdc++.h>

using namespace std;

#include <ext/pb_ds/assoc_container.hpp>
using namespace __gnu_pbds;
// #define unordered_map gp_hash_table

#define int ll
#define all(xs) xs.begin(), xs.end()
#define in(xs, a) (xs.find(a) != xs.end())
#define sz(x) (ll)(x).size()
#define rep(i, a, b) for (int i = a; i < (b); ++i)

using ll = long long;
using pii = pair<int, int>;
using pll = pair<ll, ll>;
using pdd = pair<double, double>;
using vi = vector<int>;

template <typename T>
vector<T> make(T init, size_t size) { return vector<T>(size, init); }
template <typename T, typename... Args>
auto make(T init, size_t first, Args... sizes)
{
    auto inner = make<T>(init, sizes...);
    return vector<decltype(inner)>(first, inner);
}

const int INF = 2e9;
const int MOD = 1e9 + 7;

signed main()
{
    cin.tie(0)->sync_with_stdio(0);

    vector<vector<string>> mazes;
    string s;
    vector<string> curr;
    bool read_next = false;
    while (cin >> s)
    {
        bool a = true;
        for (int i = 0; i < size(s); i++)
        {
            a &= s[i] == '#';
        }
        if (a)
        {
            read_next = !read_next;
        }
        if (read_next)
        {
            curr.push_back(s);
        }
        else
        {
            mazes.push_back(curr);
            curr.clear();
        }
    }

    struct State
    {
        int num_robots = 0;
        pii state[12];

        int hash()
        {
            int B = 10'000;
            int P = pow(10LL, 16LL) + 61;
            int res = 0;
            for (int i = 0; i < num_robots; i++)
            {
                res = (((B * res) % P) + state[i].first) % P;
                res = (((B * res) % P) + state[i].second) % P;
            }
            return res;
        }
    };

    int ans = 1;
    for (auto maze : mazes)
    {
        int n = size(maze);
        int m = size(maze[0]);

        State starting_state{};
        int found = 0;
        for (int i = 0; i < n; i++)
        {
            for (int j = 0; j < m; j++)
            {
                if (maze[i][j] == '@')
                {
                    starting_state.state[found] = {i, j};
                    found++;
                }
            }
        }
        starting_state.num_robots = found;

        unordered_map<int, int> dist;
        dist[starting_state.hash()] = 0;
        queue<State> q({starting_state});
        while (!q.empty())
        {
            State curr = q.front();
            q.pop();
            int h_curr = curr.hash();

            bool is_final_state = true;
            int idx = 0;
            for (pii x : curr.state)
            {
                is_final_state &= maze[x.first][x.second] == 'S';
                idx++;
                if (idx == curr.num_robots)
                {
                    break;
                }
            }
            if (is_final_state)
            {
                ans *= dist[h_curr];
                break;
            }

            pii next[4] = {
                {-1, 0},
                {1, 0},
                {0, -1},
                {0, 1}};
            for (auto [dr, dc] : next)
            {
                State new_state{};
                new_state.num_robots = curr.num_robots;
                int f = 0;
                for (auto [cr, cc] : curr.state)
                {
                    int nr = cr + dr;
                    int nc = cc + dc;
                    if (0 <= nr && nr < n && 0 <= nc && nc < m && maze[nr][nc] != '#')
                    {
                        new_state.state[f] = {nr, nc};
                    }
                    else
                    {
                        new_state.state[f] = {cr, cc};
                    }
                    f++;
                    if (f == curr.num_robots)
                    {
                        break;
                    }
                }
                int h_new = new_state.hash();
                if (!in(dist, h_new))
                {
                    dist[h_new] = dist[h_curr] + 1;
                    q.push(new_state);
                }
            }
        }
    }

    cout << ans << endl;
}
