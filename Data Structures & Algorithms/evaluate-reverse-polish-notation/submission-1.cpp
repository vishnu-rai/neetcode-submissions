class Solution {
public:
    int evalRPN(vector<string>& tokens) {
        stack<int> st;
        for(string s:tokens)
        {
            if(s=="+")
            {
                int a=st.top();
                st.pop();
                int b= st.top();
                st.pop();
                int c=a+b;
                cout<<a<<s<<b<<"="<<c<<endl;
                st.push(c);
            }
            else if(s=="-")
            {
                int a=st.top();
                st.pop();
                int b= st.top();
                st.pop();
                int c=b-a;
                cout<<a<<s<<b<<"="<<c<<endl;
                st.push(c); 
            }
            else if(s=="/")
            {
                int a=st.top();
                st.pop();
                int b= st.top();
                st.pop();
                int c=b/a;
                cout<<a<<s<<b<<"="<<c<<endl;
                st.push(c);
            }
            else if(s=="*")
            {
                int a=st.top();
                st.pop();
                int b= st.top();
                st.pop();
                int c=a*b;
                cout<<a<<s<<b<<"="<<c<<endl;
                st.push(c);
            }
            else
            {
                int t=stoi(s);
                st.push(t);
            }
        }
        return st.top();
    }
};
