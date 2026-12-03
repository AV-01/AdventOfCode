#include <bits/stdc++.h>
using namespace std;

vector<string> split(string s, const string& delimiter) {
    vector<string> tokens;
    size_t pos = 0;
    string token;
    while ((pos = s.find(delimiter)) != string::npos) {
        token = s.substr(0, pos);
        tokens.push_back(token);
        s.erase(0, pos + delimiter.length());
    }
    tokens.push_back(s);

    return tokens;
}

void vectorDemo() {
    cout << "\n=== Vector Demo ===\n";
    vector<int> v;
    v.reserve(6);
    v = {1, 2, 3, 4, 5};

    // Basic operations
    v.push_back(6);                    // Add element at end
    v.pop_back();                      // Remove last element
    v.insert(v.begin() + 2, 10);       // Insert at position
    v.erase(v.begin() + 2);            // Remove from position
    
    // Access
    cout << "Front: " << v.front() << ", Back: " << v.back() << "\n";
    cout << "At index 2: " << v[2] << "\n";
    
    // Size operations
    cout << "Size: " << v.size() << "\n";
    v.resize(10, 0);  // Resize and fill with 0s
}

void setDemo() {
    cout << "\n=== Set Demo ===\n";
    set<int> s = {4, 1, 3, 2, 5, 1}; // Automatically sorted, no duplicates
    
    s.insert(6);                      // Insert element
    s.erase(1);                       // Remove element
    
    // Find element
    auto it = s.find(3);
    if (it != s.end())
        cout << "Found: " << *it << "\n";
    
    // Lower/Upper bound
    cout << "Lower bound of 3: " << *s.lower_bound(3) << "\n";
    cout << "Upper bound of 3: " << *s.upper_bound(3) << "\n";
}

void mapDemo() {
    cout << "\n=== Map Demo ===\n";
    map<string, int> mp;
    
    // Insert elements
    mp["apple"] = 1;
    mp["banana"] = 2;
    mp.insert({"orange", 3});
    
    // Access and check existence
    if (mp.count("apple"))
        cout << "apple exists with value: " << mp["apple"] << "\n";
    
    // Iterate
    for (const auto& pair : mp)
        cout << pair.first << ": " << pair.second << "\n";
}

void priorityQueueDemo() {
    cout << "\n=== Priority Queue Demo ===\n";
    // Max heap (default)
    priority_queue<int> maxpq;
    // Min heap
    priority_queue<int, vector<int>, greater<int>> minpq;
    
    maxpq.push(3); maxpq.push(1); maxpq.push(4);
    cout << "Max heap top: " << maxpq.top() << "\n";
    
    minpq.push(3); minpq.push(1); minpq.push(4);
    cout << "Min heap top: " << minpq.top() << "\n";
}

void stackQueueDemo() {
    cout << "\n=== Stack and Queue Demo ===\n";
    stack<int> st;
    queue<int> q;
    
    // Stack operations
    st.push(1);
    st.push(2);
    st.push(3);
    cout << "Stack top: " << st.top() << "\n";
    st.pop();
    
    // Queue operations
    q.push(1); q.push(2); q.push(3);
    cout << "Queue front: " << q.front() << "\n";
    cout << "Queue back: " << q.back() << "\n";
    q.pop();
}

void dequeDemo() {
    cout << "\n=== Deque Demo ===\n";
    deque<int> dq = {1, 2, 3};
    
    dq.push_front(0);        // Add to front
    dq.push_back(4);         // Add to back
    dq.pop_front();          // Remove from front
    dq.pop_back();           // Remove from back
    
    cout << "Front: " << dq.front() << ", Back: " << dq.back() << "\n";
}

void algorithmsDemo() {
    cout << "\n=== Algorithms Demo ===\n";
    vector<int> v = {4, 2, 5, 3, 1};
    
    // Sorting
    sort(v.begin(), v.end());                    // Sort ascending
    sort(v.begin(), v.end(), greater<int>());    // Sort descending
    
    // Binary search
    bool exists = binary_search(v.begin(), v.end(), 3);
    auto lb = lower_bound(v.begin(), v.end(), 3);  // First element >= 3
    auto ub = upper_bound(v.begin(), v.end(), 3);  // First element > 3
    
    // Min/Max
    auto [minIt, maxIt] = minmax_element(v.begin(), v.end());
    cout << "Min: " << *minIt << ", Max: " << *maxIt << "\n";
    
    // Sum
    int sum = accumulate(v.begin(), v.end(), 0);
    cout << "Sum: " << sum << "\n";
    
    // Count
    int count_var = count(v.begin(), v.end(), 3);
    cout << "Count of 3: " << count_var << "\n";
    
    // Find
    auto findIt = find(v.begin(), v.end(), 3);
    if (findIt != v.end())
        cout << "Found 3 at position: " << (findIt - v.begin()) << "\n";
    
    // Reverse
    reverse(v.begin(), v.end());
    
    // Next permutation
    next_permutation(v.begin(), v.end());
}

int main() {
    vectorDemo();
    setDemo();
    mapDemo();
    priorityQueueDemo();
    stackQueueDemo();
    dequeDemo();
    algorithmsDemo();
    cout << endl;
    return 0;
}