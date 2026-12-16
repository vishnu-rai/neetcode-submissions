/*
// Definition for a Node.
class Node {
public:
    int val;
    Node* next;
    Node* random;
    
    Node(int _val) {
        val = _val;
        next = NULL;
        random = NULL;
    }
};
*/

class Solution {
public:
    Node* copyRandomList(Node* head) {
        map<Node*,Node*> data;
        data[nullptr] = nullptr;
        Node* temp = head;
        while(temp)
        {
            Node* copy = new Node(temp->val);
            data[temp]=copy;
            temp=temp->next;
        }
        temp = head;
        while(temp)
        {
            Node* copy = data[temp];
            copy->next = data[temp->next];
            copy->random = data[temp->random];
            temp=temp->next;
        }

        return data[head];
    }
};
