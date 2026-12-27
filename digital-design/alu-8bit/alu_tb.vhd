library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

entity alu_tb is
end alu_tb;

architecture Behavioral of alu_tb is

    -- test edilen component
    component alu
        Port (
            A      : in  STD_LOGIC_VECTOR(7 downto 0);
            B      : in  STD_LOGIC_VECTOR(7 downto 0);
            opcode : in  STD_LOGIC_VECTOR(3 downto 0);
            result : out STD_LOGIC_VECTOR(7 downto 0);
            Z      : out STD_LOGIC;
            C      : out STD_LOGIC;
            O      : out STD_LOGIC
        );
    end component;

    -- sinyal tanimlari
    signal A      : STD_LOGIC_VECTOR(7 downto 0) := (others => '0');
    signal B      : STD_LOGIC_VECTOR(7 downto 0) := (others => '0');
    signal opcode : STD_LOGIC_VECTOR(3 downto 0) := (others => '0');
    signal result : STD_LOGIC_VECTOR(7 downto 0);
    signal Z      : STD_LOGIC;
    signal C      : STD_LOGIC;
    signal O      : STD_LOGIC;

begin

    -- ALU'yu bagliyoruz
    uut: alu port map (
        A      => A,
        B      => B,
        opcode => opcode,
        result => result,
        Z      => Z,
        C      => C,
        O      => O
    );

    process
    begin

        -- ===== ADD (0000) =====
        -- Test 1: 15 + 10 = 25, Z=0
        A <= "00001111"; B <= "00001010"; opcode <= "0000";
        wait for 20 ns;

        -- Test 2: carry olmayan normal toplama
        A <= "00110010"; B <= "00010100"; opcode <= "0000";
        wait for 20 ns;

        -- Test 3: carry olan toplama (200 + 100 = 300, 8 bite sigmaz)
        A <= "11001000"; B <= "01100100"; opcode <= "0000";
        wait for 20 ns;

        -- ===== SUB (0001) =====
        -- Test 4: 10 - 10 = 0, Z=1
        A <= "00001010"; B <= "00001010"; opcode <= "0001";
        wait for 20 ns;

        -- Test 5: 20 - 5 = 15
        A <= "00010100"; B <= "00000101"; opcode <= "0001";
        wait for 20 ns;

        -- Test 6: borrow (5 - 10, sonuc negatif)
        A <= "00000101"; B <= "00001010"; opcode <= "0001";
        wait for 20 ns;

        -- ===== AND (0010) =====
        -- Test 7: 10101010 AND 11110000 = 10100000
        A <= "10101010"; B <= "11110000"; opcode <= "0010";
        wait for 20 ns;

        -- Test 8: AND sonucu 0 olmali
        A <= "10101010"; B <= "01010101"; opcode <= "0010";
        wait for 20 ns;

        -- ===== OR (0011) =====
        -- Test 9: 10101010 OR 01010101 = 11111111
        A <= "10101010"; B <= "01010101"; opcode <= "0011";
        wait for 20 ns;

        -- Test 10: OR
        A <= "00001111"; B <= "11110000"; opcode <= "0011";
        wait for 20 ns;

        -- ===== XOR (0100) =====
        -- Test 11: ayni sayilarla XOR = 0
        A <= "10110101"; B <= "10110101"; opcode <= "0100";
        wait for 20 ns;

        -- Test 12: farkli sayilarla XOR
        A <= "10101010"; B <= "11110000"; opcode <= "0100";
        wait for 20 ns;

        -- ===== NOT (0101) =====
        -- Test 13: NOT 00000000 = 11111111
        A <= "00000000"; B <= "00000000"; opcode <= "0101";
        wait for 20 ns;

        -- Test 14: NOT 10101010 = 01010101
        A <= "10101010"; B <= "00000000"; opcode <= "0101";
        wait for 20 ns;

        -- ===== INC (0110) =====
        -- Test 15: 5 + 1 = 6
        A <= "00000101"; B <= "00000000"; opcode <= "0110";
        wait for 20 ns;

        -- Test 16: 255 + 1 = 0 (overflow, carry=1, Z=1)
        A <= "11111111"; B <= "00000000"; opcode <= "0110";
        wait for 20 ns;

        -- ===== DEC (0111) =====
        -- Test 17: 5 - 1 = 4
        A <= "00000101"; B <= "00000000"; opcode <= "0111";
        wait for 20 ns;

        -- Test 18: 0 - 1, borrow olur
        A <= "00000000"; B <= "00000000"; opcode <= "0111";
        wait for 20 ns;

        wait; -- simulasyon bitti
    end process;

end Behavioral;
