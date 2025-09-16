CREATE TABLE alias (
    alias_id NUMBER PRIMARY KEY,
    alias NVARCHAR2(1000),
    player_id NUMBER,
    CONSTRAINT fk_player
        FOREIGN KEY (player_id)
        REFERENCES player(player_id)
);

CREATE SEQUENCE alias_seq START WITH 1 INCREMENT BY 1;

CREATE OR REPLACE TRIGGER alias_trig
BEFORE INSERT ON ALIAS
FOR EACH ROW
BEGIN
    :NEW.alias_id := alias_seq.NEXTVAL;
END;
/

CREATE INDEX idx_alias_player ON alias(player_id);