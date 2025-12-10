#define _CRT_SECURE_NO_WARNINGS
#include <bits/stdc++.h>
using namespace std;

int encodeXY(int x, int y) {
    return (x << 4) | y;
}

pair<int, int> decodeXY(int v) {
    int a = (v >> 4) & 0x0F;
    int b = v & 0x0F;
    return { a,b };
}

int moveXY(int v, int cnt) {
    auto p = decodeXY(v);
    int a = p.first, b = p.second;
    if (cnt == 0) b = (b + 1) % 16;
    else if (cnt == 1) b = (b + 15) % 16;
    else if (cnt == 2) a = (a + 1) % 16;
    else if (cnt == 3) a = (a + 15) % 16;
    return encodeXY(a, b);
}

int calculate() {
    int x = rand() % 16, y = rand() % 16;
    int cnt1 = encodeXY(x, y);
    cout << "原x：" << bitset<4>(x) << "，原y：" << bitset<4>(y)
        << "，cnt1编码：" << bitset<8>(cnt1) << "\n";

    int x1 = rand() % 16, y1 = rand() % 16;
    int cnt2 = encodeXY(x1, y1);
    cout << "原x1：" << bitset<4>(x1) << "，原y1：" << bitset<4>(y1)
        << "，cnt2编码：" << bitset<8>(cnt2) << "\n";

    int count = 0;
    while (cnt1 != cnt2) {
        cnt1 = moveXY(cnt1, rand() % 4);
        cnt2 = moveXY(cnt2, rand() % 4);
        count++;
        //cout << count << "\n";
        cout << "此时cnt1小球坐标：" << bitset<8>(cnt1)
            << "，cnt2小球坐标：" << bitset<8>(cnt2) << "\n";
    }
    cout << "相遇时cnt1小球坐标：" << bitset<8>(cnt1)
        << "，cnt2小球坐标：" << bitset<8>(cnt2) << "\n";
    return count;
}

int main() {
    srand(time(0));
    double ans = 0;
    for (int i = 0; i < 10000; i++) ans += calculate();
    ans /= 10000;
    cout << "平均次数：" << ans << "\n";
}
