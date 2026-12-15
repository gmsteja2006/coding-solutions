#include <iostream>
using namespace std;

int main() {
    bool x, y;
    cin >> boolalpha >> x >> y;
    bool p,q,r,s;
    // code here
    p=x &y;
    q=x||y;
    r=!x;
    s=!y;

    cout << (p ? "true" : "false") << " " << (q ? "true" : "false") << " "
         << (r ? "true" : "false") << " " << (s ? "true" : "false");

    return 0;
}