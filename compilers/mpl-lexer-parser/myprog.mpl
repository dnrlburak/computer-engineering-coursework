begin
int: x, y;
float: a,b;
char: c,d;

x = 10;
y = 20;
a=1.5;
b=a+y/x;

c='x';
d='y';

if (x == y) {
    x=x+1;
} else {
    y=y-1;
}

while (x>0) {
    x=x-1;
    a=a*2;
}
end
