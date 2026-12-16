class Solution {
public:
    bool isValid(string s) {
        stack<char> st;
        for(char ch:s)
        {
            if(ch =='('||ch=='{'||ch=='[')
                st.push(ch);
            else
            {
                if(st.empty())
                    return 0;
                char t= st.top();
                st.pop();
                if(ch == ')'&& t!='(')
                    return 0;
                else if(ch==']'&&t!='[')
                    return 0;
                else if(ch=='}'&&t!='{')
                    return 0;
            }
        }
        if(st.empty())
            return 1;
        return 0;
    }
};
