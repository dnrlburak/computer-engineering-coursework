library IEEE;
use IEEE.STD_LOGIC_1164.ALL;
use IEEE.STD_LOGIC_UNSIGNED.ALL;

entity alu is
    Port (
        A      : in  STD_LOGIC_VECTOR(7 downto 0);
        B      : in  STD_LOGIC_VECTOR(7 downto 0);
        opcode : in  STD_LOGIC_VECTOR(3 downto 0);
        result : out STD_LOGIC_VECTOR(7 downto 0);
        Z      : out STD_LOGIC;
        C      : out STD_LOGIC;
        O      : out STD_LOGIC
    );
end alu;

architecture Behavioral of alu is

    signal res_temp : STD_LOGIC_VECTOR(8 downto 0); -- 9 bit, carry icin

begin

    process(A, B, opcode)
    begin
        -- varsayilan degerler
        res_temp <= (others => '0');
        O <= '0';

        case opcode is

            when "0000" => -- ADD
                res_temp <= ('0' & A) + ('0' & B);

            when "0001" => -- SUB
                res_temp <= ('0' & A) - ('0' & B);

            when "0010" => -- AND
                res_temp <= '0' & (A and B);

            when "0011" => -- OR
                res_temp <= '0' & (A or B);

            when "0100" => -- XOR
                res_temp <= '0' & (A xor B);

            when "0101" => -- NOT A
                res_temp <= '0' & (not A);

            when "0110" => -- INC
                res_temp <= ('0' & A) + 1;

            when "0111" => -- DEC
                res_temp <= ('0' & A) - 1;

            when others =>
                res_temp <= (others => '0');

        end case;
    end process;

    -- sonuclari ata
    result <= res_temp(7 downto 0);

    -- Zero flag
    Z <= '1' when res_temp(7 downto 0) = "00000000" else '0';

    -- Carry flag (9. bit)
    C <= res_temp(8);

    -- Overflow flag (ADD ve SUB icin isaretli tasma)
    O <= '1' when (opcode = "0000" and A(7) = '0' and B(7) = '0' and res_temp(7) = '1') else
         '1' when (opcode = "0000" and A(7) = '1' and B(7) = '1' and res_temp(7) = '0') else
         '1' when (opcode = "0001" and A(7) = '0' and B(7) = '1' and res_temp(7) = '1') else
         '1' when (opcode = "0001" and A(7) = '1' and B(7) = '0' and res_temp(7) = '0') else
         '0';

end Behavioral;
