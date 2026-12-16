#include <bits/stdc++.h>
using namespace std;

int main() {
    int T;
    cin>>T;
    while(T--){
        int N;
        cin>>N;
        vector<int> A(N);
        vector<int> freq(N+1,0);
        for(int i=0;i<N;i++){
            cin>>A[i];
            freq[A[i]]++;
        }
        
        int s=0;
        int d=0;
        for(int i=1;i<=N;i++){
            if (freq[i]==1) {
                s++;
            }
            else if (freq[i]>=2){
                d+=freq[i];
            }
        }
        int ans = d + min(s,2);
        cout<<ans<<endl;
    }
}


// Synced seamlessly with LeetHub Pro
// Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
// Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna