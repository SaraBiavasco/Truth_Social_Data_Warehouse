USE [Group_ID_14_DB];
GO

/* Rimozione tabelle Python (rispettando le dipendenze FK) */
DROP TABLE IF EXISTS dbo.Events_python;
DROP TABLE IF EXISTS dbo.Users_python;
DROP TABLE IF EXISTS dbo.EventDates_python;
DROP TABLE IF EXISTS dbo.Truths_python;
GO

/* Rimozione tabelle SSIS (rispettando le dipendenze FK) */
DROP TABLE IF EXISTS dbo.Events_IS;
DROP TABLE IF EXISTS dbo.Users_IS;
DROP TABLE IF EXISTS dbo.EventDates_IS;
DROP TABLE IF EXISTS dbo.Truths_IS;
GO

/* Python*/

CREATE TABLE dbo.Users_python (
    UserId              INT             NOT NULL,
    Username            NVARCHAR(255)   NULL,
    FollowerCount       INT             NULL,

    PRIMARY KEY (UserId)
);
GO

CREATE TABLE dbo.EventDates_python (
    DateId          INT           NOT NULL,
    MonthId         INT           NULL,
    EventDay        TINYINT           NULL,
    EventMonth      TINYINT           NULL,
    EventSeason     NVARCHAR(20)  NULL,
    EventYear       SMALLINT           NULL,

    PRIMARY KEY (DateId)
);
GO

CREATE TABLE dbo.Truths_python (
    TruthId          BIGINT          NOT NULL,
    IsRetruth        BIT             NULL,
    IsReply          BIT             NULL,
    OriginalTruth    BIGINT          NULL,
    TruthRetruthed   BIGINT          NULL,
    Category         NVARCHAR(100)   NULL,

    PRIMARY KEY (TruthId)
);
GO

CREATE TABLE dbo.Events_python (
    EventId           INT         NOT NULL,
    UserId            INT         NOT NULL,
    AuthorId          INT         NOT NULL,
    TruthId           BIGINT      NOT NULL,
    DateId            INT         NOT NULL,
    EventDateTimeET   TIME(0)         NULL,
    EventType         VARCHAR(3)  NULL,
    Hashtag           NVARCHAR(512) NULL,
    MediaSizeMB       FLOAT       NULL,         

    PRIMARY KEY (EventId),
    FOREIGN KEY (UserId) REFERENCES dbo.Users_python(UserId),
    FOREIGN KEY (AuthorId) REFERENCES dbo.Users_python(UserId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_python(TruthId),
    FOREIGN KEY (DateId) REFERENCES dbo.EventDates_python(DateId)
);
GO

/* SSIS*/

CREATE TABLE dbo.Users_IS (
    UserId              INT             NOT NULL,
    Username            NVARCHAR(255)   NULL,
    FollowerCount       INT             NULL,

    PRIMARY KEY (UserId)
);
GO

CREATE TABLE dbo.EventDates_IS (
    DateId          INT           NOT NULL,
    MonthId         INT           NULL,
    EventDay        TINYINT           NULL,
    EventMonth      TINYINT           NULL,
    EventSeason     NVARCHAR(20)  NULL,
    EventYear       SMALLINT           NULL,

    PRIMARY KEY (DateId)
);
GO

CREATE TABLE dbo.Truths_IS (
    TruthId          BIGINT          NOT NULL,
    IsRetruth        BIT             NULL,
    IsReply          BIT             NULL,
    OriginalTruth    BIGINT          NULL,
    TruthRetruthed   BIGINT          NULL,
    Category         NVARCHAR(100)   NULL,

    PRIMARY KEY (TruthId)
);
GO

CREATE TABLE dbo.Events_IS (
    EventId           INT         NOT NULL,
    UserId            INT         NOT NULL,
    AuthorId          INT         NOT NULL,
    TruthId           BIGINT      NOT NULL,
    DateId            INT         NOT NULL,
    EventDateTimeET   TIME(0)         NULL,
    EventType         VARCHAR(3)  NULL,
    Hashtag           NVARCHAR(512) NULL,
    MediaSizeMB       FLOAT       NULL,         

    PRIMARY KEY (EventId),
    FOREIGN KEY (UserId) REFERENCES dbo.Users_IS(UserId),
    FOREIGN KEY (AuthorId) REFERENCES dbo.Users_IS(UserId),
    FOREIGN KEY (TruthId) REFERENCES dbo.Truths_IS(TruthId),
    FOREIGN KEY (DateId) REFERENCES dbo.EventDates_IS(DateId)
);
GO